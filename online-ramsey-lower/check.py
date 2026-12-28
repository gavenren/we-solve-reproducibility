"""Corollary 2 of Conlon-Fox-Grinshpun-He from their Theorem 1 (m=n, p=1/2, c=d<=n/2):
condition 2 * 2^{-(C(n,2)-c(c-1))} (2N)^{n-c} <= 1/2. For each n, the largest admissible N (exact integer arithmetic,
optimised over integer c <= n/2) and log2(N)/n, compared with 2-sqrt(2); also checks base 2^{2-sqrt2} > sqrt2."""
import math
def maxN(n):
    best=0;bc=None
    for c in range(0,n//2+1):
        E=n*(n-1)//2-c*(c-1)-2; k=n-c   # need (2N)^k <= 2^E
        lo,hi=0,1<<(E//k+2)
        while lo<hi:
            mid=(lo+hi+1)//2
            if (2*mid)**k <= 1<<E if E>=0 else False: lo=mid
            else: hi=mid-1
        if lo>best: best,bc=lo,c
    return best,bc
for n in (10,20,50,100,200,400):
    N,c=maxN(n)
    print(f"n={n}: r~(n,n) > N = 2^{math.log2(N):.2f}, log2(N)/n={math.log2(N)/n:.4f}, best c={c} (c/n={c/n:.3f}); sqrt2^n = 2^{n/2:.1f}")
print("2-sqrt2 =",2-math.sqrt(2),"; 1-1/sqrt2 =",1-1/math.sqrt(2),"; 2^(2-sqrt2) - sqrt2 =",2**(2-math.sqrt(2))-math.sqrt(2))
