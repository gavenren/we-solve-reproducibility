"""Konyagin-Laba digit-box construction for |A + alpha A|, alpha transcendental (record prb_57141ba7).
For transcendental alpha, sum c_i alpha^i with integer c_i are distinct for distinct coefficient vectors, so
|B+alpha B| = number of distinct coefficient vectors (a_0, a_1+b_0, ..., a_{m-1}+b_{m-2}, b_{m-1}).
(1) brute-force that count for small h, m and compare with h^2 (2h-1)^(m-1);
(2) for N = 10^k, minimise h^2(2h-1)^(m-1) over boxes with h^m >= N (a subset of size N has no larger sumset)
    and report log(ratio/1)/sqrt(log N) against the record's limiting constant 2 sqrt(log 2) = 1.6651."""
import itertools, math
ok=True
for h in range(2,6):
    for m in range(1,5):
        B=list(itertools.product(range(h),repeat=m))
        S={tuple([a[0]]+[a[i]+b[i-1] for i in range(1,m)]+[b[m-1]]) for a in B for b in B}
        ok&= len(S)==h*h*(2*h-1)**(m-1)
print("(1) |B+aB| = h^2(2h-1)^(m-1) for 2<=h<=5, 1<=m<=4:",ok)
for k in (6,12,24,48,96,200,400,1000,4000,20000):
    lnN=k*math.log(10); best=None
    for m in range(1,int(lnN/math.log(2))+2):
        lh=lnN/m
        h=math.exp(lh) if lh<700 else float('inf')
        if h<1e15: h=math.ceil(h-1e-9); lh=math.log(h)
        if h<2: break
        val=2*lh+(m-1)*(lh+math.log(2-1/h))-lnN   # log(|B+aB|/N), h = least base with h^m >= N
        if best is None or val<best[0]: best=(val,m)
    print(f"(2) N=10^{k}: best m={best[1]}, log(|A+aA|/N) <= {best[0]:.2f}, ratio to sqrt(log N) = {best[0]/math.sqrt(lnN):.4f}")
print("record's constant 2*sqrt(log 2) =",2*math.sqrt(math.log(2)))
