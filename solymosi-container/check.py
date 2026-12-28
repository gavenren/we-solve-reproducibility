"""Common container X in F_p^* with |A+B| + |AC| <= 4m-2 for all A,B,C in X, m = ceil(sqrt(pN)).
For primes p and several N: build I={1..m}, J={g^0..g^{m-1}}, find lambda with |I cap lambda J| >= N (exhaustive over lambda,
also checking that the average is m^2/(p-1)), take X of size N, verify |X+X| <= 2m-1, |XX| <= 2m-1 (these contain all A+B, AC).
Also: Alon's example A=B=C=[1,k], k=floor(sqrt p): |A+B|+|AC| = 2k-1 + M(k) < p (M(k) = distinct products, computed)."""
from math import isqrt
def prim_root(p):
    fac=[]; n=p-1; d=2
    while d*d<=n:
        if n%d==0:
            fac.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: fac.append(n)
    return next(g for g in range(2,p) if all(pow(g,(p-1)//f,p)!=1 for f in fac))
def isprime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
primes=[p for p in range(101,3000) if isprime(p)][::23]
cnt=0; worst=0
for p in primes:
    g=prim_root(p)
    for N in sorted({1,2,int(p**0.5),int(p**0.6),int(p**0.75),int(p**0.9),p//3,p-1}):
        if N<1 or N>p-1: continue
        m=isqrt(p*N); m = m if m*m>=p*N else m+1
        if m>p-1: continue
        I=set(range(1,m+1)); J=[pow(g,i,p) for i in range(m)]
        cnt_l=[0]*p
        for x in I:
            for y in J: cnt_l[x*pow(y,p-2,p)%p]+=1
        tot=sum(cnt_l); best=next((l for l in range(1,p) if cnt_l[l]>=N),None)
        assert tot==m*m and best is not None   # average m^2/(p-1) >= N
        X=sorted(I.intersection(best*x%p for x in J))[:N]
        S={(a+b)%p for a in X for b in X}; P={(a*b)%p for a in X for b in X}
        assert len(S)<=2*m-1 and len(P)<=2*m-1
        worst=max(worst,(len(S)+len(P))/(4*m-2)); cnt+=1
print(f"{cnt} (p,N) cases over {len(primes)} primes in [101,3000): containers found, |X+X|+|XX| <= 4m-2 always (max ratio {worst:.3f})")
for p in (10007,100003,1000003):
    k=isqrt(p); M=len({a*b for a in range(1,k+1) for b in range(1,k+1)})
    print(f"Alon example p={p}: k={k}, |A+B|+|AC| = {2*k-1}+{M} = {2*k-1+M} < p: {2*k-1+M<p}  (M(k)/k^2={M/k/k:.3f})")
