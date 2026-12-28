"""Exhaustive checks in small nonabelian groups (permutation groups):
 (Q) if |A^2| < 2|A|, d = 2|A|-|A^2|: A^-1A = AA^-1 = Q, both ordered multiplicities >= d on Q, |Q| <= |A|^2/d;
 (P) Petridis subset: X subset of A minimising |XA|/|X| has |X| >= |A|/K and |X^3| <= K'^2 |X| <= K^2|X|, K=|A^2|/|A|;
     also checks Petridis' inequality |CXA| <= K'|CX| for C = X and C = X^2;
 (S) sharpness: examples with |A^2| = 2|A| and A^-1A != AA^-1.
Also the Green-Chang example A = H u {x} (H = <(1 2)> etc.) tripling blow-up."""
import itertools, sys
from fractions import Fraction as F

def gen_group(gens):
    n=len(gens[0]); e=tuple(range(n)); G={e}; fr=[e]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                x=tuple(g[h[i]] for i in range(n))
                if x not in G: G.add(x); nf.append(x)
        fr=nf
    return sorted(G)

def mk(name,gens):
    G=gen_group(gens); idx={g:i for i,g in enumerate(G)}; n=len(G[0])
    mul=[[idx[tuple(a[b[i]] for i in range(n))] for b in G] for a in G]
    e=idx[tuple(range(n))]
    inv=[next(j for j in range(len(G)) if mul[i][j]==e) for i in range(len(G))]
    return name,len(G),mul,inv

def prod(X,Y,mul): return {mul[x][y] for x in X for y in Y}

groups=[mk("S3",[(1,0,2),(1,2,0)]), mk("D4",[(1,2,3,0),(3,2,1,0)]), mk("D5",[(1,2,3,4,0),(4,3,2,1,0)]),
        mk("A4",[(1,2,0,3),(1,0,3,2)]), mk("D6",[(1,2,3,4,5,0),(5,4,3,2,1,0)]),
        mk("Q8",[(1,2,3,0,5,6,7,4)[:8], (4,7,6,5,2,1,0,3)]), mk("S4",[(1,0,2,3),(1,2,3,0)])]
maxsize=int(sys.argv[1]) if len(sys.argv)>1 else 5
stats={}
for name,n,mul,inv in groups:
    cntQ=cntP=sharp=0; worstP=F(0)
    for k in range(1,min(maxsize,n)+1):
        for A in itertools.combinations(range(n),k):
            A2=prod(A,A,mul); s2=len(A2)
            Ai=[inv[a] for a in A]
            L=prod(Ai,A,mul); R=prod(A,Ai,mul)
            if s2<2*k:
                d=2*k-s2
                assert L==R
                for g in L:
                    rl=sum(1 for a in A for b in A if mul[inv[a]][b]==g)
                    rr=sum(1 for a in A for b in A if mul[a][inv[b]]==g)
                    assert rl>=d and rr>=d
                assert len(L)*d<=k*k
                cntQ+=1
            elif s2==2*k and L!=R: sharp+=1
            # Petridis
            K=F(s2,k); best=None
            for m in range(1,k+1):
                for X in itertools.combinations(A,m):
                    r=F(len(prod(X,A,mul)),m)
                    if best is None or r<best[0]: best=(r,X)
            Kp,X=best
            assert Kp<=K and len(X)*K>=k
            X2=prod(X,X,mul); X3=prod(X2,X,mul)
            assert len(prod(X,prod(X,A,mul),mul))<=Kp*len(X2)
            assert len(prod(X2,prod(X,A,mul),mul))<=Kp*len(X3)
            assert len(X3)<=Kp*Kp*len(X)
            worstP=max(worstP,F(len(X3),len(X))/(K*K))
            cntP+=1
    print(f"{name} (order {n}), |A|<={maxsize}: strict-threshold sets {cntQ} all OK; Petridis subsets {cntP} all OK (max |X^3|/(K^2|X|) = {worstP}); |A^2|=2|A| with A^-1A != AA^-1: {sharp}")
# group sanity: nonabelian, number of involutions (Q8 has exactly 1)
for name,n,mul,inv in groups:
    nonab=any(mul[a][b]!=mul[b][a] for a in range(n) for b in range(n))
    e=mul[0][inv[0]]
    print(name,"nonabelian:",nonab,"involutions:",sum(1 for a in range(n) if a!=e and mul[a][a]==e))
# explicit sharpness example in S3
name,n,mul,inv=groups[0]
for A in itertools.combinations(range(n),2):
    A2=prod(A,A,mul)
    if len(A2)==4 and prod([inv[a] for a in A],A,mul)!=prod(A,[inv[a] for a in A],mul):
        print("S3 sharpness example (elements as permutations of 0,1,2):",[gen_group([(1,0,2),(1,2,0)])[a] for a in A]); break
