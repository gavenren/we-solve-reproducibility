"""Function-field prime-pair singular series, k=2, exact degree-box means.
S(h1,h2) = prod_P (1-nu_P/Q)/(1-1/Q)^2 depends only on d = h1-h2 != 0:
  P | d : factor 1/(1-1/Q);   P not| d : factor (1-2/Q)/(1-1/Q)^2 = 1 - 1/(Q-1)^2  (0 when Q=2).
Mean over ordered distinct pairs in B_m (normalised by q^{2m}) = q^{-m} * sum_{0 != d, deg d < m} S(d).
Primes of degree >= m never divide d: their contribution is the convergent product prod_{deg P>=m} (1-1/(Q-1)^2),
computed with the exact count of monic irreducibles of each degree (Gauss/Moebius) up to degree 200 (tail < 1e-50).
Also: (i) exact check of the record's local occupancy moment formula by enumerating residue tuples (q=2,3; k<=4; a<=3)."""
from fractions import Fraction as Fr
from itertools import product
import math
def mobius(n):
    r=1;p=2;m=n
    while p*p<=m:
        if m%p==0:
            m//=p
            if m%p==0: return 0
            r=-r
        p+=1
    return -r if m>1 else r
def nirr(q,n): return sum(mobius(n//e)*q**e for e in range(1,n+1) if n%e==0)//n
# polynomial arithmetic over F_q, polys as tuples low->high
def pmod(a,b,q):
    a=list(a)
    while len(a)>=len(b) and any(a):
        while a and a[-1]==0: a.pop()
        if len(a)<len(b): break
        c=a[-1]*pow(b[-1],q-2,q)%q; s=len(a)-len(b)
        for i,bi in enumerate(b): a[s+i]=(a[s+i]-c*bi)%q
        while a and a[-1]==0: a.pop()
    return tuple(a)
def monics(q,n): return [tuple(c)+(1,) for c in product(range(q),repeat=n)]
def irreducibles(q,n):
    out=[]
    for f in monics(q,n):
        if all(pmod(f,g,q)!=() for e in range(1,n//2+1) for g in irreducibles_cache[e]): out.append(f)
    return out
for q in (2,3):
    irreducibles_cache={}
    for e in range(1,12): irreducibles_cache[e]=irreducibles(q,e) if e<=8 else None
    if q==3:
        pass
    print(f"q={q}")
    M = 8 if q==2 else 6
    for m in range(1,M+1):
        tail=1.0
        for n in range(m,201):
            Q=q**n; tail*= (1-1/(Q-1)**2)**nirr(q,n) if Q>2 else 0.0
        primes=[P for e in range(1,m) for P in irreducibles_cache[e]]
        total=0.0
        for d in product(range(q),repeat=m):
            if not any(d): continue
            dd=tuple(d)
            while dd and dd[-1]==0: dd=dd[:-1]
            s=1.0
            for P in primes:
                Q=q**(len(P)-1)
                if pmod(dd,P,q)==(): s*=1/(1-1/Q)
                else: s*=(1-2/Q)/(1-1/Q)**2
            total+=s
        print(f"  m={m}: mean = {total*tail/q**m:.6f}")
# (i) occupancy formula
def stirling2(k,j): return sum((-1)**(j-i)*math.comb(j,i)*i**k for i in range(j+1))//math.factorial(j)
ok=True
for Q in (2,3,4,5):
    for k in range(1,5):
        for a in range(1,4):
            lhs=Fr(0)
            for t in product(range(Q),repeat=k):
                nu=len(set(t)); lhs+=(Fr(1)-Fr(nu,Q))**a/(Fr(1)-Fr(1,Q))**(k*a)
            lhs/=Q**k
            rhs=(Fr(1)-Fr(1,Q))**(-k*a)*sum(Fr(math.perm(Q,j)*stirling2(k,j),Q**k)*(Fr(1)-Fr(j,Q))**a for j in range(1,min(k,Q)+1))
            ok&= lhs==rhs
print("occupancy moment formula exact for Q in {2,3,4,5}, k<=4, a<=3:",ok)
