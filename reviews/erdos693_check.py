"""Checks for ERDOS-693-A3 (gaps in integers with a divisor in (n,2n)).
1. Theorem 2 construction (*) at n = 10^6 (and a few larger n): exact integer arithmetic
   for many m in [n, n^2], including boundary regions; verify d in (n,2n), d*q = y >= m,
   y - m <= 12/5 sqrt(n) + 2.
2. Brute-force G(n,2) for n <= 400 (sieve), report max G(n,2)/sqrt(n).
3. Proposition 3 consistency for n = 10..69: every window of length G(n,2) in [n+1, n^2-1]
   contains a (2n-1)-smooth integer."""
import math, random
from math import isqrt
random.seed(0)
def construct(n,m):
    # small-m branch
    if m<=2*n-1: y=max(m,n+1); return y, y
    if m<=4*n-2:
        y=m if m%2==0 and m>=2*n+2 else (m+1 if (m+1)%2==0 and m+1>=2*n+2 else 2*n+2); return y,y//2
    if m*5<=24*n*math.isqrt(n)*1 and 25*m*m<=576*n**3:   # m <= 24/5 n^{3/2}
        X=max(m-1,4*n+1); q=X//(2*n)+2; y=(X//q+1)*q; return y,y//q
    v=-(-isqrt(n)//1)
    v=isqrt(n) if isqrt(n)**2==n else isqrt(n)+1
    B=(n+4*v)**2; b=-(-B//m); T=4*b*m+b*b; S=isqrt(T); S=S if S*S==T else S+1
    E=S*S-4*b*m; rE=isqrt(E)
    best=None
    for res in (S%(2*b),(-S)%(2*b)):
        if res<=rE:
            R=res+((rE-res)//(2*b))*(2*b)
            best=R if best is None or R>best else best
    R=best
    r=-R if (R-S)%(2*b)==0 else R
    assert (S+r)%(2*b)==0
    d=(S-r)//2; q=(S+r)//(2*b); return d*q,d
worst=0; cnt=0
for n in (10**6, 10**6+7, 2*10**6+3, 10**7+19):
    sq=math.sqrt(n); bound=12/5*sq+2
    tests=[n,n+1,2*n-1,2*n,4*n-3,4*n-2,4*n-1,4*n,4*n+1,4*n+2,n*n,n*n-1]
    c=int(24/5*n**1.5); tests+= list(range(c-50,c+50))
    tests+=[random.randint(n,n*n) for _ in range(20000)]
    tests+=[random.randint(c,n*n) for _ in range(20000)]
    for m in tests:
        y,d=construct(n,m)
        assert y>=m, (n,m,y)
        assert n<d<2*n and y%d==0, (n,m,y,d)
        worst=max(worst,(y-m)/bound); cnt+=1
print(f"1. construction (*): {cnt} values of m for n in {{1e6, 1e6+7, 2e6+3, 1e7+19}}; all y in A_n and y >= m; max (y-m)/(12/5 sqrt n + 2) = {worst:.4f}")
# 2 brute force
mx=(0,0); res=[]
for n in range(10,401):
    N=n*n; mark=bytearray(N+1)
    for d in range(n+1,2*n):
        mark[d::d]=b'\x01'*len(range(d,N+1,d))
    import numpy as np
    idx=np.flatnonzero(np.frombuffer(bytes(mark),dtype=np.uint8)[n:])+n
    G=int(np.diff(idx).max())
    res.append((n,G))
    if G/math.sqrt(n)>mx[0]: mx=(G/math.sqrt(n),n)
    if n in (100,200,300,400): print(f"2. n={n}: G(n,2)={G}, G/sqrt(n)={G/math.sqrt(n):.3f}, 12/5 sqrt(n)+3={12/5*math.sqrt(n)+3:.1f}")
print(f"   max over 10<=n<=400 of G(n,2)/sqrt(n) = {mx[0]:.3f} at n={mx[1]}; exceedances of 12/5 sqrt(n)+3: {sum(1 for n,G in res if G>12/5*math.sqrt(n)+3)}")
# 3 Proposition 3 on small n
def lpf_sieve(N):
    s=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if s[p]==p:
            for k in range(p*p,N+1,p):
                if s[k]==k: s[k]=p
    return s
ok=True
for n,G in res[:60]:
    N=n*n; spf=lpf_sieve(N)
    def maxpf(t):
        m=1
        while t>1: p=spf[t]; m=max(m,p); t//=p
        return m
    smooth=[maxpf(t)<2*n for t in range(N+1)]
    for x in range(n+1,N):
        if not any(smooth[x:x+G]): ok=False;break
print("3. Proposition 3 (windows of length G(n,2) contain a (2n)-smooth integer), n=10..69:",ok)
