"""Katz AP question: (1) literal counterexample A={0..k-2}; (2) Varnavides step of the repair, k=3:
r3(L) (largest 3-AP-free subset of [0,L)) by exhaustive search; for delta, L = least L with r3(L) < delta*L/2 ... we use
L(eta) = least L such that every subset of [0,L) of size >= eta*L has a 3-AP; then for random B in Z_N (N prime > L),
count ordered 3-APs (D != 0) and compare with delta' N (N-1) / (2 L^2), delta' = |B|/N, eta = delta'/2."""
import random, itertools
from math import ceil
for k in range(3,11):
    A=set(range(k-1)); S={a+b for a in A for b in A}
    assert len(S)==2*k-3<2*len(A)
    assert not any(all((x+j*d) in A for j in range(k)) for x in A for d in range(1,k))
print("literal counterexample A={0..k-2}: |A+A|=2k-3<2|A|, no proper k-AP, k=3..10: OK")
def has3(s): 
    s=set(s); return any(2*b-a in s for a in s for b in s if b>a)
r3=[0]
best=[()]
for L in range(1,24):
    # extend: r3(L) = max size of 3-AP-free subset of [0,L)
    m=r3[-1]
    def search(L,size):
        def rec(i,cur):
            if len(cur)==size: return True
            if len(cur)+(L-i)<size: return False
            if i==L: return False
            c=cur+[i]
            if not any(2*b-a==i for a in cur for b in cur if b>a) and rec(i+1,c): return True
            return rec(i+1,cur)
        return rec(0,[])
    r3.append(m+1 if search(L,m+1) else m)
print("r3(L), L=1..23:",r3[1:])
def Lof(eta):
    return next((L for L in range(1,24) if r3[L] < ceil(eta*L - 1e-12)), 10**9)
random.seed(1); worst=1e9; tested=0
for N in [31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]:
    for dens in [0.8,0.85,0.9,0.95]:
        for t in range(5):
            B=set(random.sample(range(N),int(dens*N))); dp=len(B)/N; L=Lof(dp/2)
            if L>=N: continue
            cnt=sum(1 for x in B for D in range(1,N) if (x+D)%N in B and (x+2*D)%N in B)
            bound=dp*N*(N-1)/(2*L*L); assert cnt>=bound, (N,dens,cnt,bound)
            worst=min(worst,cnt/bound); tested+=1
print(f"Varnavides count >= delta' N(N-1)/(2L^2): {tested} random B in Z_N (N prime 31..101, densities 0.8-0.95; low densities need L beyond exhaustive range), min ratio {worst:.2f}")
