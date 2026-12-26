"""Erdős #361: exact F_c(n) for small n versus Gamma_n(c) of Zhuang–Li–Cai–Yang (arXiv:2612.28414).

F_c(n) = max |A|, A ⊆ {1..floor(cn)}, n not a subset sum of A.  Exact by branch and bound
(subset sums kept as a Python-int bitset).  Gamma_n(c) from (1.1)-(1.2) of the paper, in exact
rationals: S(d) = sup_k Leb(U_k ∩ [0,d]), U_k = ∪_{j≥1} (j/(k+1), j/k);
P_m(d) = (1/m) Σ_{j=0}^{m-1} (d - j/(m-1))_+ ;  M_n(d) = max{S(d), d/g(n), P_{p(n)}(d)};
Gamma_n(c) = (c-1/2)_+ + M_n(d), d = min(c,1-c).  Checks the paper's all-n bound
F_c(n) >= n*Gamma_n(c) - 2 and reports F_c(n) - n*Gamma_n(c).
"""
from fractions import Fraction as Fr
import sys
def leb_Uk(k,d):
    tot=Fr(0); j=1
    while Fr(j,k+1) < d:
        a=Fr(j,k+1); b=min(Fr(j,k),d)
        if b>a: tot+=b-a
        j+=1
    return tot
def S(d):
    best=Fr(0)
    for k in range(1,400):
        best=max(best,leb_Uk(k,d))
    return best
def P(m,d): return sum(max(d-Fr(j,m-1),Fr(0)) for j in range(m))/m
def g(n):
    k=1
    while n%k==0: k+=1
    return k
def p(n):
    q=2
    while True:
        if all(q%r for r in range(2,q)) and n%q: return q
        q+=1
def Gamma(n,c):
    if c>=1: return c-Fr(1,2)
    d=min(c,1-c)
    return max(c-Fr(1,2),Fr(0))+max(S(d),d/g(n),P(p(n),d))
def F(n,c):
    m=int(c*n)  # floor for positive rationals
    elems=list(range(m,0,-1))
    best=[0]; mask=(1<<(n+1))-1; target=1<<n
    def dfs(i,sums,size):
        if size>best[0]: best[0]=size
        if size+len(elems)-i<=best[0]: return
        for t in range(i,len(elems)):
            if size+len(elems)-t<=best[0]: return
            x=elems[t]
            ns=(sums|(sums<<x))&mask
            if not ns&target: dfs(t+1,ns,size+1)
    dfs(0,1,0)
    return best[0]
cs=[Fr(1,2),Fr(3,4),Fr(1,3),Fr(2,3),Fr(3,10),Fr(2,5)]
N=int(sys.argv[1]) if len(sys.argv)>1 else 40
Scache={}
viol=0
for c in cs:
    rows=[]
    for n in range(4,N+1):
        f=F(n,c); G=n*Gamma(n,c)
        if f < G-2: viol+=1
        rows.append(f"{n}:{f}/{float(G):.2f}")
    print(f"c={c}: n:F_c(n)/(n*Gamma_n(c))  ", ' '.join(rows), flush=True)
print("violations of F >= n*Gamma - 2:",viol)
