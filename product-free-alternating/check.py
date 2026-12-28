"""Crane-Kedlaya family F_I^x = {pi in A_d : pi(x) in I, pi(I) cap I = empty} (|I|=k, x not in I).
(1) brute force for d=6,7,8: product-free (composition (pi sigma)(y) = pi(sigma(y))) and |F| = b_d(k);
(2) no integer root of R_d(k)=1, i.e. (k+1)(d-2k)(d-2k-1) = k(d-k)(d-k-1), for 6 <= d <= 2*10^6 (all 1<=k<d/2 near rho);
(3) rho_d - sqrt(d/2) + 5/8 scaled by sqrt(d) stays bounded (mpmath root)."""
import itertools, math, sys
from fractions import Fraction
def b(d,k): return k*math.factorial(d-k)*math.factorial(d-k-1)//(2*math.factorial(d-2*k))
def sign(p):
    s=1; p=list(p); 
    for i in range(len(p)):
        while p[i]!=i: j=p[i]; p[i],p[j]=p[j],p[i]; s=-s
    return s
for d in (6,7,8):
    A=[p for p in itertools.permutations(range(d)) if sign(p)==1]
    for k in range(1,d//2+1):
        x=d-1; I=set(range(k))
        F=[p for p in A if p[x] in I and not (set(p[i] for i in I)&I)]
        assert len(F)==b(d,k), (d,k,len(F),b(d,k))
        Fs=set(F)
        if d<=7 or k<=2:
            assert not any(tuple(p[s[y]] for y in range(d)) in Fs for p in F for s in F)
    print(f"d={d}: |F|=b_d(k) for k=1..{d//2}; product-free verified{'' if d<=7 else ' for k<=2'}")
D=int(sys.argv[1]) if len(sys.argv)>1 else 2*10**6
ties=0; bad_opt=0
for d in range(6,D+1):
    r=math.sqrt(d/2)
    lo=max(1,int(r)-3); hi=min((d-1)//2,int(r)+3)
    L=lambda k:(k+1)*(d-2*k)*(d-2*k-1)-k*(d-k)*(d-k-1)   # sign of R_d(k)-1
    assert (lo==1 or L(lo)>0) and (hi==(d-1)//2 or L(hi)<0), d   # root rho_d lies in the window
    for k in range(lo,hi+1):
        if L(k)==0: ties+=1; print("tie",d,k)
print(f"integer roots of R_d(k)=1 for 6<=d<={D} (window around sqrt(d/2) shown to contain rho_d): {ties}")
# R decreasing => the root lies where R crosses 1; confirm the crossing is within the window and argmax over all k matches for d<=400
for d in range(6,401):
    ks=range(1,d//2+1); kb=max(ks,key=lambda k:b(d,k))
    R=lambda t:(t+1)/t*(d-2*t)*(d-2*t-1)/((d-t)*(d-t-1))
    lo,hi=1e-9,(d-1)/2-1e-12
    for _ in range(200):
        m=(lo+hi)/2
        if R(m)>1: lo=m
        else: hi=m
    rho=lo
    assert kb==math.ceil(rho) and abs(rho-math.sqrt(d/2))<4, (d,kb,rho)
    assert sum(1 for k in ks if b(d,k)==b(d,kb))==1
print("d=6..400: unique argmax of b_d over 1<=k<=d/2 equals ceil(rho_d) (exact integer comparison)")
import mpmath
mpmath.mp.dps=40
mx=0
for d in [10**j for j in range(2,13)]:
    R=lambda t:(t+1)/t*(d-2*t)*(d-2*t-1)/((d-t)*(d-t-1))-1
    rho=mpmath.findroot(R,mpmath.sqrt(d/2.0))
    e=(rho-mpmath.sqrt(mpmath.mpf(d)/2)+mpmath.mpf(5)/8)*mpmath.sqrt(d); mx=max(mx,abs(e))
    print(f"d=1e{len(str(d))-1}: rho={mpmath.nstr(rho,15)}, (rho-sqrt(d/2)+5/8)*sqrt(d)={mpmath.nstr(e,8)}")
