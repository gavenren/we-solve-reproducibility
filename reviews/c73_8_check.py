"""Finite checks of the examples in ECON-C73-8-A3/A2 (capital certificates)."""
from fractions import Fraction as Fr
import itertools
# Example (matching pennies on the first stage, singleton K): certificate of cost 0 for F=1{i0=j0}
F=lambda i,j: 1 if i==j else 0
A0=Fr(1,2); B0=Fr(1,2)
V={j:[F(i,j)-A0 for i in (0,1)] for j in (0,1)}
avgV=[(V[0][i]+V[1][i])/2 for i in (0,1)]
Z={i:[(1-F(i,j))-B0 for j in (0,1)] for i in (0,1)}
avgZ=[(Z[0][j]+Z[1][j])/2 for j in (0,1)]
print("matching: UC uniform average",avgV,"<=0:",all(v<=0 for v in avgV)," LC uniform average",avgZ,"<=0:",all(v<=0 for v in avgZ)," cost",A0+B0-1)
# value of F and of G=1-F is 1/2; joint family forces A,B>=1 eventually -> cost >= 1 > 1/2
# Nonattainment example: fair coin y, F = indicator of all-zero path. Doubling array A_N.
def check(N,depth=12):
    ok=True
    for t in range(depth):
        for h in itertools.product((0,1),repeat=t):
            def A(h):
                if len(h)==0: return Fr(1,2**N)
                if any(h[:min(len(h),N)]): return Fr(0)
                return Fr(2**min(len(h),N),2**N)
            ok&= (A(h+(0,))+A(h+(1,)))/2 <= A(h)
            ok&= 0<=A(h)<=1
    allzero=Fr(2**min(depth,N),2**N)
    return ok and allzero==1
print("fair-coin doubling arrays A_N: supermartingale, [0,1]-valued, value 1 on all-zero path after N steps:",all(check(N) for N in range(1,9)),"; root costs 2^-N ->0")
# unrestricted zero-cost certificate: A(empty)=0, A=1 on nonempty all-zero histories, y always plays 1, B=1
def A(h): return Fr(0) if len(h)==0 or any(h) else Fr(1)
ok=all(A(h+(1,))<=A(h) for t in range(10) for h in itertools.product((0,1),repeat=t))
print("unrestricted zero-cost certificate: column 1 at every node satisfies UC:",ok,"; cost",A(())+1-1)
