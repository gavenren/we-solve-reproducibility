"""Schur expansion of the chromatic symmetric function X_G for small graphs.
c_mu = [m_mu] X_G = number of ordered partitions of V into independent sets of sizes mu.
Solve c_mu = sum_lambda a_lambda K_{lambda,mu} (Kostka numbers) for a_lambda."""
import itertools, functools, sys
from fractions import Fraction

def partitions(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for k in range(min(n,maxp),0,-1):
        for rest in partitions(n-k,k): yield (k,)+rest

@functools.lru_cache(None)
def kostka(lam, mu):
    # number of SSYT of shape lam and content mu: remove the largest entry (a horizontal strip of size mu[-1])
    if sum(lam)!=sum(mu): return 0
    if not mu: return 1 if not lam else 0
    k=mu[-1]; rest=mu[:-1]
    tot=0
    # enumerate shapes nu subset lam with lam/nu horizontal strip of size k
    def rec(i, nu, rem):
        nonlocal tot
        if i==len(lam):
            if rem==0:
                nn=tuple(x for x in nu if x>0); tot_add(nn)
            return
        lo=lam[i+1] if i+1<len(lam) else 0
        for v in range(lam[i], lo-1, -1):
            d=lam[i]-v
            if d>rem: break
            rec(i+1, nu+[v], rem-d)
    acc=[0]
    def tot_add(nn): acc[0]+=kostka(nn, rest)
    rec(0,[],k)
    return acc[0]

def chrom_schur(n, edges):
    adj=[0]*n
    for u,v in edges: adj[u]|=1<<v; adj[v]|=1<<u
    indep=[True]*(1<<n)
    for S in range(1,1<<n):
        low=S&-S; i=low.bit_length()-1; R=S^low
        indep[S]=indep[R] and not (adj[i]&R)
    bysize={}
    for S in range(1<<n):
        if indep[S]: bysize.setdefault(bin(S).count('1'),[]).append(S)
    @functools.lru_cache(None)
    def N(used, mu):
        if not mu: return 1 if used==(1<<n)-1 else 0
        free=((1<<n)-1)^used
        # canonical: the first block must contain the lowest free vertex only if parts are equal? simpler: count ordered blocks directly
        return sum(N(used|S, mu[1:]) for S in bysize.get(mu[0],[]) if S&used==0)
    parts=list(partitions(n))
    c={mu:N(0,mu) for mu in parts}
    # solve c_mu = sum_lam a_lam K[lam,mu]; K is unitriangular in dominance (lex order works)
    a={}
    for lam in parts:  # lex decreasing order: K[lam,mu]!=0 only if lam >= mu in dominance, so solve from top
        pass
    order=sorted(parts, reverse=True)
    for mu in order:
        s=c[mu]-sum(a[l]*kostka(l,mu) for l in a)
        a[mu]=s  # K[mu,mu]=1
    return a,c
if __name__=='__main__':
    # sanity: claw K_{1,3} and path P4
    a,_=chrom_schur(4,[(0,1),(0,2),(0,3)]); print('claw',{k:v for k,v in a.items() if v})
    a,_=chrom_schur(3,[(0,1),(1,2)]); print('P3',{k:v for k,v in a.items() if v})
