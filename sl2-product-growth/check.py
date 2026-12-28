"""Check, in SL_2(F_p) for p = 5, 7, 11, the second-moment inequality
   sum_g (r(g) - |A||B|/N)^2 <= (N/D) |A|(1-|A|/N) |B|(1-|B|/N),  r(g) = #{(a,b) in AxB: ab = g},
and its consequence |AB| >= N / (1 + N^2 (1-|A|/N)(1-|B|/N) / (D|A||B|)), D = (p-1)/2 (GAP: mindeg_out.txt).
Sets: random of many sizes, subgroups (Borel, unipotent, diagonal), cosets and unions of these."""
import itertools, random, numpy as np
random.seed(2)
for p in (5,7,11):
    G=[m for m in itertools.product(range(p),repeat=4) if (m[0]*m[3]-m[1]*m[2])%p==1]
    idx={m:i for i,m in enumerate(G)}; N=len(G); assert N==p*(p*p-1)
    mul=lambda x,y:((x[0]*y[0]+x[1]*y[2])%p,(x[0]*y[1]+x[1]*y[3])%p,(x[2]*y[0]+x[3]*y[2])%p,(x[2]*y[1]+x[3]*y[3])%p)
    T=np.array([[idx[mul(x,y)] for y in G] for x in G],dtype=np.int32)
    D=(p-1)//2
    Bor=[i for i,m in enumerate(G) if m[2]==0]; U=[i for i,m in enumerate(G) if m[2]==0 and m[0]==1]; Dg=[i for i,m in enumerate(G) if m[1]==0 and m[2]==0]
    fam=[Bor,U,Dg]
    for _ in range(20):
        g=random.randrange(N); fam.append(sorted({T[g,b] for b in Bor})); fam.append(sorted(set(Bor)|{T[g,b] for b in Bor}))
    for _ in range(300):
        fam.append(random.sample(range(N),random.randint(1,N)))
    tests=0; worst_m=0; worst_s=0
    for A in fam:
        for B in random.sample(fam,6):
            r=np.bincount(T[np.ix_(A,B)].ravel(),minlength=N).astype(float)
            a,b=len(A),len(B); lhs=((r-a*b/N)**2).sum(); rhs=N/D*a*(1-a/N)*b*(1-b/N)
            assert lhs<=rhs+1e-6, (p,a,b,lhs,rhs)
            S=(r>0).sum(); bound=N/(1+N*N*(1-a/N)*(1-b/N)/(D*a*b)); assert S>=bound-1e-9
            if rhs>0: worst_m=max(worst_m,lhs/rhs)
            worst_s=max(worst_s,bound/S); tests+=1
    print(f"p={p}: N={N}, D={D}, {tests} pairs (A,B): second-moment inequality and |AB| bound hold; max lhs/rhs={worst_m:.3f}, max bound/|AB|={worst_s:.3f}")
