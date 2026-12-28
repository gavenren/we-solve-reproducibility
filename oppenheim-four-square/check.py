"""Q_alpha(u,v) = |u|^2 - alpha |v|^2 on Z^4 x Z^4. Exact brute force of H_alpha(eps) = min ||(u,v)||_inf with 0<|Q|<eps,
versus N_alpha(eps) = min{n>=1 : ||n alpha|| < eps}, checking (1/2)sqrt(N) <= H <= sqrt((alpha+1) N) for eps < min(alpha,1/2).
High precision via mpmath (50 digits) for the comparisons."""
import mpmath as mp, bisect, math
mp.mp.dps=50
def sums4(h):
    sq=[i*i for i in range(h+1)]
    S=set()
    for a in sq:
        for b in sq:
            if b<a: continue
            for c in sq:
                if c<b: continue
                for d in sq:
                    if d<c: continue
                    S.add(a+b+c+d)
    return sorted(S)
def N(alpha,eps):
    n=1
    while True:
        x=n*alpha; d=abs(x-mp.nint(x))
        if d<eps: return n
        n+=1
def H(alpha,eps,hmax=400):
    for h in range(1,hmax+1):
        S=sums4(h); Sset=S
        for k in S:
            if k==0: continue
            t=alpha*k; i=bisect.bisect_left(S,int(mp.floor(t)))
            for m in S[max(0,i-1):i+2]:
                q=abs(m-t)
                if 0<q<eps: return h
        # k=0: |m|<eps<1/2 forces m=0 (excluded)
    return None
cases=[("sqrt2",mp.sqrt(2)),("sqrt3",mp.sqrt(3)),("golden",(1+mp.sqrt(5))/2),("e",mp.e),("pi",mp.pi),("1/sqrt7",1/mp.sqrt(7))]
viol=0; rows=0
for name,a in cases:
    for j in range(1,15):
        eps=mp.mpf(2)**(-j)
        if not eps<min(a,mp.mpf(1)/2): continue
        n=N(a,eps); h=H(a,eps)
        lo=mp.sqrt(n)/2; hi=mp.sqrt((a+1)*n); ok= lo<=h<=hi
        viol+= (not ok); rows+=1
        print(f"{name:8s} eps=2^-{j:2d}: N={n:6d}  H={h:4d}  bounds [{mp.nstr(lo,5)}, {mp.nstr(hi,5)}]  {'OK' if ok else 'VIOLATION'}  H*sqrt(eps)={mp.nstr(h*mp.sqrt(eps),4)}")
print(f"{rows} cases, {viol} violations")
