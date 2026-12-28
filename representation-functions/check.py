"""Representation functions nu = 1_A * 1_B for finite A,B in Z (Lev's question).
(1) Exhaustive over A,B subsets of [0,L] (min 0 each; L<=8 total span): verify Lev's sorted-column condition, Pollard's
    inequality and the record's mirrored fibre condition sum_d min(nu(n-d),nu(n+d)) >= C(nu(n),2).
(2) Sufficiency test: enumerate ALL functions nu on [0,S] with nu(0),nu(S)>=1, total mass m <= MMAX, and find those that pass
    column + Pollard + mirrored + endpoint (nu(min)=nu(max)=1) conditions but are NOT realisable."""
import itertools, sys
from math import comb
L=int(sys.argv[1]) if len(sys.argv)>1 else 8; MMAX=int(sys.argv[2]) if len(sys.argv)>2 else 9
def nu_of(A,B):
    S=max(A)+max(B); v=[0]*(S+1)
    for a in A:
        for b in B: v[a+b]+=1
    return tuple(v)
def column(v):
    r=sorted([x for x in v if x>0],reverse=True)
    return all(r[k]**2<=sum(r[k:]) for k in range(len(r)))
def mirrored(v):
    S=len(v)-1; g=lambda n: v[n] if 0<=n<=S else 0
    return all(sum(min(g(n-d),g(n+d)) for d in range(1,S+1))>=comb(v[n],2) for n in range(S+1))
def pollard(v,a,b):
    N=lambda t: sum(1 for x in v if x>=t)
    return all(sum(N(i) for i in range(1,t+1))>=t*(a+b-t) for t in range(1,min(a,b)+1))
real={}; npairs=0
for SA in range(0,L+1):
    Aset=[(0,)+c+((SA,) if SA>0 else ()) for k in range(0,max(SA-1,0)+1) for c in itertools.combinations(range(1,SA),k)] if SA>0 else [(0,)]
    for SB in range(0,L+1-SA):
        Bset=[(0,)+c+((SB,) if SB>0 else ()) for k in range(0,max(SB-1,0)+1) for c in itertools.combinations(range(1,SB),k)] if SB>0 else [(0,)]
        for A in Aset:
            for B in Bset:
                v=nu_of(A,B); npairs+=1
                assert column(v) and mirrored(v) and pollard(v,len(A),len(B)), (A,B,v)
                real.setdefault(v,set()).add((len(A),len(B)))
print(f"(1) {npairs} pairs (A,B) with span <= {L}: column, Pollard and mirrored conditions all hold; {len(real)} distinct functions")
# (2) candidate functions with span S <= L and mass <= MMAX
bad=[]
for S in range(0,L+1):
    for m in range(1,MMAX+1):
        facts=[(a,m//a) for a in range(1,m+1) if m%a==0]
        # compositions of m into S+1 parts with endpoints 1
        def comps(n,parts):
            if parts==0:
                if n==0: yield ()
                return
            if parts==1: yield (n,); return
            for x in range(0,n+1):
                for rest in comps(n-x,parts-1): yield (x,)+rest
        if S==0:
            cands=[(m,)]
        else:
            cands=[(1,)+mid+(1,) for mid in comps(m-2,S-1)] if m>=2 else []
        for v in cands:
            if not (column(v) and mirrored(v)): continue
            if not any(pollard(v,a,b) and a+b-1<=S+1 for a,b in facts): continue
            if v not in real: bad.append(v)
print(f"(2) functions with span <= {L}, mass <= {MMAX} passing column+Pollard+mirrored+endpoint but NOT realisable: {len(bad)}")
for v in sorted(bad,key=lambda v:(sum(v),len(v)))[:15]: print("   ",v)
